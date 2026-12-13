---
type: "Dataset"
title: "Principales Centros Poblados"
description: "Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.PrincipalesCentrosPoblados"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.PrincipalesCentrosPoblados)"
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
      es: "Principales Centros Poblados"
    alt_label:
      - "mdpdd:PrincipalesCentrosPoblados"
      - "geobolivia_mdpdd.PrincipalesCentrosPoblados"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.PrincipalesCentrosPoblados/mdpdd:PrincipalesCentrosPoblados.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167161
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Principales Centros Poblados

Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002

## Ficha técnica

- **Capa original:** `mdpdd:PrincipalesCentrosPoblados`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.PrincipalesCentrosPoblados`](https://archive.org/details/geobolivia_mdpdd.PrincipalesCentrosPoblados)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.PrincipalesCentrosPoblados) (`https://archive.org/details/geobolivia_mdpdd.PrincipalesCentrosPoblados`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
