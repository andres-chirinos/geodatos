---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Geomorfología"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la geomorfologia y la informacion relevante, en el marco del Plan Director Cuenca Rio Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/metadata.json"
    title: "Metadatos de geonode:geomorfologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Geomorfología"
    alt_label:
      - "geonode:geomorfologia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1519254
      sha256: "f0093a6459743da3ae588fa84f6372f98e61ba23753ab70c82cf33ba137960d3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5794491
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 797391
      sha256: "9c2550ca69649b1c7071f996ea04a1f9a010e959f4a4d7cfcafd5d05a6746f73"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535933, -17.869933, -65.581183, -17.231558]
---

# Plan Director Cuenca Río Rocha - Geomorfología

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la geomorfologia y la informacion relevante, en el marco del Plan Director Cuenca Rio Rocha.

## Ficha técnica

- **Capa original:** `geonode:geomorfologia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3030
- **Extensión WGS84:** `[-66.535933, -17.869933, -65.581183, -17.231558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia`).
[^metadata]: Metadatos de geonode:geomorfologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia/datapackage.json`).
