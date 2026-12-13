---
type: "Dataset"
title: "Localidades"
description: "Localidades registradas en el censo 2001"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_2001/metadata.json"
    title: "Metadatos de geonode:localidades_2001_ en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localidades"
    alt_label:
      - "geonode:localidades_2001_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2069812
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23757841
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localidades

Localidades registradas en el censo 2001

## Ficha técnica

- **Capa original:** `geonode:localidades_2001_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43961

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_2001`).
[^metadata]: Metadatos de geonode:localidades_2001_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_2001/metadata.json`).
