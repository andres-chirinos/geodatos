---
type: "Dataset"
title: "Municipios Propuestos Instalación Pozos, Bolivia 2020"
description: "muestra los municipios propuestos para la instalación de pozos, de acuerdo a la recurrencia y nivel de riesgo de sequía se proponen los siguientes municipios para la implementación de pozos de agua. Información obtenida del Viceministerio de Defensa Civil en fecha 29 de agosto del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddef.Municipios_propuesta_pozos"
    title: "Ítem archivado en Archive.org (geobolivia_mddef.Municipios_propuesta_pozos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Propuestos Instalación Pozos, Bolivia 2020"
    alt_label:
      - "mddef:Municipios_propuesta_pozos"
      - "geobolivia_mddef.Municipios_propuesta_pozos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddef.Municipios_propuesta_pozos/mddef:Municipios_propuesta_pozos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 860068
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios Propuestos Instalación Pozos, Bolivia 2020

muestra los municipios propuestos para la instalación de pozos, de acuerdo a la recurrencia y nivel de riesgo de sequía se proponen los siguientes municipios para la implementación de pozos de agua. Información obtenida del Viceministerio de Defensa Civil en fecha 29 de agosto del 2020.

## Ficha técnica

- **Capa original:** `mddef:Municipios_propuesta_pozos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddef.Municipios_propuesta_pozos`](https://archive.org/details/geobolivia_mddef.Municipios_propuesta_pozos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddef.Municipios_propuesta_pozos) (`https://archive.org/details/geobolivia_mddef.Municipios_propuesta_pozos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
