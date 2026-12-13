---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Zonas Urbanas"
description: "PDCRGu (Plan Director de la Cuenca del Río Guadalquivir). Estructuras urbanas mayores a dos hectáreas en la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/metadata.json"
    title: "Metadatos de geonode:urbano_2015_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Zonas Urbanas"
    alt_label:
      - "geonode:urbano_2015_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27434
      sha256: "6396f0dde5dac58d4db7606c33e816a8133209fe1038cd14afb7f3f04269ad4d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45714
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28192
      sha256: "7160291867844ffa307719a299fd649175db0e46bd27d4d879b6b631d27f1896"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.77484, -21.698503, -64.649383, -21.406999]
---

# Plan Director Cuenca Río Guadalquivir - Zonas Urbanas

PDCRGu (Plan Director de la Cuenca del Río Guadalquivir). Estructuras urbanas mayores a dos hectáreas en la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:urbano_2015_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.77484, -21.698503, -64.649383, -21.406999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_2015_1`).
[^metadata]: Metadatos de geonode:urbano_2015_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_2015_1/datapackage.json`).
