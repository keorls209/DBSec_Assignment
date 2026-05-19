FROM postgres:11.2-alpine

RUN mkdir -p /opt/erp_secrets && \
    echo "FLAG{CVE_2019_9193_P0stgr3s_0S_Cmd_Ex3c_M4st3r}" > /opt/erp_secrets/flag.txt && \
    chmod 400 /opt/erp_secrets/flag.txt && \
    chown postgres:postgres /opt/erp_secrets/flag.txt

RUN echo "FLAG NOT here try again" > /flag.txt

EXPOSE 5432