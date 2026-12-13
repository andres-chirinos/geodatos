---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Entidades Financieras"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las entidades financieras, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/metadata.json"
    title: "Metadatos de geonode:entidades_financieras en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Entidades Financieras"
    alt_label:
      - "geonode:entidades_financieras"
      - "geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4978
      sha256: "7381d7474a864565c2a2ad09707f8d98a21af8aced55bb9000ca4bdbc57b69ef"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5930
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20729
      sha256: "0599d7da097b9d1aeec18267655a70b31cf73faebbabff63460a4cc8521bc3a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.580236, -18.202778, -64.431272, -17.575394]
---

# Plan Director Cuenca Río Mizque - Entidades Financieras

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las entidades financieras, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:entidades_financieras`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.580236, -18.202778, -64.431272, -17.575394]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_entidades_financieras`).
[^metadata]: Metadatos de geonode:entidades_financieras en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_entidades_financieras/datapackage.json`).
