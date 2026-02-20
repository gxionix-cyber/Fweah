1. mkdir tplinux

2. cd tplinux

3. touch fic1.txt fic2.txt fichier.md image.jpg exos.md exoos.txt 

4.  mkdir ./tplinux DosA
    cd DosA
    mkdir DosB DosC
    cd ../
    mkdir DosD

5. mv fi* ./DosA/DosB

6. cd ./DosA/DosB
    cp fic1.txt /workspaces/Fweah/tplinux/DosA
    cp fic2.txt /workspaces/Fweah/tplinux/DosA/DosC
    cp fichier.md /workspaces/Fweah/tplinux/DosD

7.  cd ../ 
    cd ../
    echo bonjour tout le monde > fic1.txt


8. find ./ *.???

9.  mv exoos.txt exos.txt
  
10. nano supprimer.sh
        rm /workspaces/Fweah/tplinux
    chmod 766 supprimer.sh
