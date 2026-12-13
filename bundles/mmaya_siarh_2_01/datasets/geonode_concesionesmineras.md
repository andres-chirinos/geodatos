---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Concesiones Mineras"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las concesiones mineras, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/metadata.json"
    title: "Metadatos de geonode:concesionesmineras en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Concesiones Mineras"
    alt_label:
      - "geonode:concesionesmineras"
      - "geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14898
      sha256: "4831793dba6cf513cb339fdb85d1648ed5e388ddc55d780b5eee25b8d0303a16"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48607
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30227
      sha256: "2623df68b5977948e3b579e6ffc8adfcd793ac9f89c10ced43a8543663d0ce63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.61644, -18.289802, -64.322833, -17.79632]
---

# Plan Director Cuenca Río Mizque - Concesiones Mineras

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las concesiones mineras, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:concesionesmineras`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-65.61644, -18.289802, -64.322833, -17.79632]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_concesionesmineras`).
[^metadata]: Metadatos de geonode:concesionesmineras en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesionesmineras/datapackage.json`).
