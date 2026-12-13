---
type: "Dataset"
title: "Cuencas_Nivel5"
description: "Capa vectorial hidrografia:Cuencas_Nivel5 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/metadata.json"
    title: "Metadatos de hidrografia:Cuencas_Nivel5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas_Nivel5"
    alt_label:
      - "hidrografia:Cuencas_Nivel5"
      - "geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60307582
      sha256: "65332700d8b43b84d6e275b81fb25d3e17f0005b2b753418381d180ea73dcf3a"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 202626008
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9037764
      sha256: "aec4b89b3a6e7e4ac8558c3d5cfccfcf16f27b0803a658a6fd0cc6e28c44d657"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Cuencas_Nivel5

Capa vectorial hidrografia:Cuencas_Nivel5 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hidrografia:Cuencas_Nivel5`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1996
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas_nivel5`).
[^metadata]: Metadatos de hidrografia:Cuencas_Nivel5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas_nivel5/datapackage.json`).
