---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Establecimientos Educativos"
description: "PDCR_G (Plan Director de la Cuenca Río Guadalquivir). Cobertura de Establecimientos de Educación identificados dentro de la Cuenca del Rio Guadalquivir, en base a datos del Ministerio de Educación."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/metadata.json"
    title: "Metadatos de geonode:esta_educacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Establecimientos Educativos"
    alt_label:
      - "geonode:esta_educacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34019
      sha256: "3e08f92627e2fef2888d28ab4b03aa8d0e2cb3c76eab29fad0a4ce4caac7f6f1"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 189872
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36911
      sha256: "baf17439dd1e8d9afa317380bd2ba76452547f86cbcc19ccbe683bc1f7ce7d03"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.996379, -22.018204, -64.435905, -21.217902]
---

# Plan Director Cuenca Río Guadalquivir - Establecimientos Educativos

PDCR_G (Plan Director de la Cuenca Río Guadalquivir). Cobertura de Establecimientos de Educación identificados dentro de la Cuenca del Rio Guadalquivir, en base a datos del Ministerio de Educación.

## Ficha técnica

- **Capa original:** `geonode:esta_educacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 248
- **Extensión WGS84:** `[-64.996379, -22.018204, -64.435905, -21.217902]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_esta_educacion`).
[^metadata]: Metadatos de geonode:esta_educacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_esta_educacion/datapackage.json`).
