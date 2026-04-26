# Jupyter-Notebooks

Jupyter notebook is built into the docker image as a project dependency, and
can be used for experimentation in dev.

The default set up runs the main program by default, but can instead run jupyter
notebook. For convenience of experimentation, the source code of the main
program is available for import in the jupyter notebook.

To avoid a significant number of software vulnerabilities, Jupyter should not be
run in the production environment. (Ideally we do not even include jupyter in
the production build, but this can be an exercise for the future.)

## Enable Jupyter Notebooks

To set up for Jupyter notebooks, do the following:

1. Create a container mount point with the right permissions, so jupyter
   notebooks can be persisted in the docker host.
    * This directory needs to be created BEFORE running docker compose.
        ```
        mkdir -p jupyter-notebooks
        sudo chown -R 3142:3142 jupyter-notebooks
        ```
    * If docker created the directory (by mounting the directory BEFORE the
      directory exists), it will be owned by `root`. Run ONLY the chown command
      to fix the permissions.
1. Modify the `docker-compose.override.yml`:
    * Set an additional environment variable so that `main.py` launches jupyter.
    * Set PYTHONPATH so that application code can be imported from jupyter.
    * Set up port forwarding from docker host to docker container, so that the
      jupyter web client is accessible from the docker host.
    * Mount the above-mentioned directory.
    ```
    services:
      jupydocker:
        environment:
          - JD_JUPYTER=1
          - PYTHONPATH=/var/lib/app/src
        ports:
          - 8888:8888
        volumes:
          - ./jupyter-notebooks:/home/appuser/
    ```

Note that jupyter notebooks are for experimentation and are NOT committed back
to the repository. As such, `./jupyter-notebooks` is listed in the `.gitignore`
file.


