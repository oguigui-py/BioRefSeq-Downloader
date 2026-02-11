import os
from Bio import Entrez

def buscar_ids_refseq(especie, email_usuario):
    """
    Pesquisa no NCBI e retorna uma lista de IDs de assembleia RefSeq.
    """
    Entrez.email = email_usuario
    try:
        print(f"🔬 Pesquisando IDs para: {especie}...")
        # Filtro para pegar apenas RefSeq e a versão mais recente
        termo = f"{especie}[Organism] AND \"latest refseq\"[filter]"
        
        handle = Entrez.esearch(db="assembly", term=termo, retmax=50)
        record = dict(Entrez.read(handle))
        handle.close()

        id_list = record.get("IdList", [])
        return id_list
    except Exception as e:
        print(f"⚠️ Erro na busca: {e}")
        return []

def baixar_todos_refseq(id_list, pasta_destino, email_usuario, especie_input):
    """
    Itera sobre a lista de IDs e baixa os arquivos .fna.gz renomeando-os.
    """
    Entrez.email = email_usuario
    sucessos = 0
    total = len(id_list)
    
    # Prepara o nome da espécie (remove espaços)
    especie_limpa = especie_input.replace(" ", "_")

    for i, assembly_id in enumerate(id_list, start=1):
        try:
            print(f"🧬 [{i}/{total}] Processando: {assembly_id}")
            
            # Obtendo o sumário para extrair o link FTP
            handle = Entrez.esummary(db="assembly", id=assembly_id)
            summary_data = dict(Entrez.read(handle))
            handle.close()

            # Navegando na estrutura de dados do NCBI
            ds_list = summary_data.get('DocumentSummarySet', {}).get('DocumentSummary', [])
            if not ds_list:
                continue
            
            summary = ds_list[0]
            # Prioridade para RefSeq, fallback para GenBank
            ftp_path = summary.get('FtpPath_RefSeq', '') or summary.get('FtpPath_GenBank', '')
            
            if ftp_path:
                # Constrói o link do arquivo genômico
                base_name = os.path.basename(ftp_path)
                download_url = f"{ftp_path}/{base_name}_genomic.fna.gz"
                download_url = download_url.replace("ftp://", "https://")
                
                # Define o nome conforme solicitado: Nome_sp1.fna.gz
                nome_arquivo = f"{especie_limpa}_sp{i}.fna.gz"
                caminho_completo = os.path.join(pasta_destino, nome_arquivo)

                print(f"📡 Baixando {nome_arquivo}...")
                
                # Comando curl para o Mac (seguindo redirecionamentos com -L)
                exit_code = os.system(f'curl -L "{download_url}" -o "{caminho_completo}"')
                
                if exit_code == 0:
                    sucessos += 1
                else:
                    print(f"❌ Erro no curl para o ID {assembly_id}")
            
        except Exception as e:
            print(f"⚠️ Falha ao processar índice {i}: {e}")

    return sucessos