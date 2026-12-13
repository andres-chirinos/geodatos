---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Unidades Educativas"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las establecimientos de educacion, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/metadata.json"
    title: "Metadatos de geonode:educacion_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Unidades Educativas"
    alt_label:
      - "geonode:educacion_2013"
      - "geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40182
      sha256: "9d1f8cfa6300f43453f9fab91b52bc82ee9b98e897a02eb7b00653e9f116bd7c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 299712
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38995
      sha256: "868116a275aff1659aa10af999508d373b9a7fcd47cb432aa1d751a5f01ea49c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.745351, -18.71705, -64.121789, -17.529682]
---

# Plan Director Cuenca Río Mizque - Unidades Educativas

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las establecimientos de educacion, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:educacion_2013`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 411
- **Extensión WGS84:** `[-65.745351, -18.71705, -64.121789, -17.529682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_educacion_2013`).
[^metadata]: Metadatos de geonode:educacion_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_educacion_2013/datapackage.json`).
