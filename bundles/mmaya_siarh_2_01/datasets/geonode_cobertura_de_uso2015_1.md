---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Cobertura de Uso Actual de la Tierra 2015"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante del Uso Actual de la Tierra de Bolivia (COBUSO-2015) es un instrumento técnico que describe en términos de cobertura de la tierra, todos los recursos existentes, identificando el uso actual d…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/metadata.json"
    title: "Metadatos de geonode:cobertura_de_uso2015_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Cobertura de Uso Actual de la Tierra 2015"
    alt_label:
      - "geonode:cobertura_de_uso2015_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10315435
      sha256: "615fb44eee6dde1ab2b6933e7f04ba3a013bdae39638b1cda02dcea858be1a20"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27690287
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8223753
      sha256: "f40ddfdb4764c264d6dff102396b41185b6c13c0c4164d09a53e95fff282d92c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director Cuenca Río Guadalquivir - Cobertura de Uso Actual de la Tierra 2015

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante del Uso Actual de la Tierra de Bolivia (COBUSO-2015) es un instrumento técnico que describe en términos de cobertura de la tierra, todos los recursos existentes, identificando el uso actual del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:cobertura_de_uso2015_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 41984
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_de_uso2015_1`).
[^metadata]: Metadatos de geonode:cobertura_de_uso2015_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_de_uso2015_1/datapackage.json`).
