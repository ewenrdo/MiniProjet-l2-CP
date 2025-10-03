#!/bin/bash
if find . -type d -name "* *" | grep -q .; then
   echo "Il existe au moins un sous-répertoire contenant des espaces dans son nom."
   find . -type d -name "* *"
   exit 1
else
    echo "Aucun sous-répertoire contenant des espaces dans son nom n'a été trouvé."
    exit 0
fi
