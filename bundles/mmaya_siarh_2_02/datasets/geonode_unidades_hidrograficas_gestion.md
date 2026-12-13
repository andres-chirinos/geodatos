---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande – Unidades Hidrográficas"
description: "PDCRG (Plan Director de la Cuenca Río Grande) Muestra las unidades hidrográficas del Plan Director del Río Grande. Delimitación de Cuencas realizadas según la metodología Pfafstetter."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/metadata.json"
    title: "Metadatos de geonode:unidades_hidrograficas_gestion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande – Unidades Hidrográficas"
    alt_label:
      - "geonode:unidades_hidrograficas_gestion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6339047
      sha256: "cd4dd0c596277362cfffaa1e06c2421c93c60b8045d97a73c2bf87223cbaff80"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20714794
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1287132
      sha256: "f140d8558f0aca98bcd0e59158aef99b68607fd12e11fb62372fdf883751b6ab"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.891879, -20.100376, -62.473142, -15.927313]
---

# Plan Director Cuenca Rio Grande – Unidades Hidrográficas

PDCRG (Plan Director de la Cuenca Río Grande) Muestra las unidades hidrográficas del Plan Director del Río Grande. Delimitación de Cuencas realizadas según la metodología Pfafstetter.

## Ficha técnica

- **Capa original:** `geonode:unidades_hidrograficas_gestion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1686
- **Extensión WGS84:** `[-66.891879, -20.100376, -62.473142, -15.927313]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidades_hidrograficas_gestion`).
[^metadata]: Metadatos de geonode:unidades_hidrograficas_gestion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_hidrograficas_gestion/datapackage.json`).
