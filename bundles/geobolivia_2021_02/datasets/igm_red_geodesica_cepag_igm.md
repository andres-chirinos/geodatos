---
type: "Dataset"
title: "Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)"
description: "Este mapa contiene las estaciones continuas distribuidos en toda Bolivia, el presente conjunto de datos fue preparado, publicado y digitalizado el 2014 por la sección Centro de Procesamiento y Analisis GNSS (CEPAG) del IGM."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.Red_Geodesica_CEPAG_IGM"
    title: "Ítem archivado en Archive.org (geobolivia_igm.Red_Geodesica_CEPAG_IGM)"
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
      es: "Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)"
    alt_label:
      - "igm:Red_Geodesica_CEPAG_IGM"
      - "geobolivia_igm.Red_Geodesica_CEPAG_IGM"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.Red_Geodesica_CEPAG_IGM/igm:Red_Geodesica_CEPAG_IGM.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12670
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)

Este mapa contiene las estaciones continuas distribuidos en toda Bolivia, el presente conjunto de datos fue preparado, publicado y digitalizado el 2014 por la sección Centro de Procesamiento y Analisis GNSS (CEPAG) del IGM.

## Ficha técnica

- **Capa original:** `igm:Red_Geodesica_CEPAG_IGM`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.Red_Geodesica_CEPAG_IGM`](https://archive.org/details/geobolivia_igm.Red_Geodesica_CEPAG_IGM)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.Red_Geodesica_CEPAG_IGM) (`https://archive.org/details/geobolivia_igm.Red_Geodesica_CEPAG_IGM`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
