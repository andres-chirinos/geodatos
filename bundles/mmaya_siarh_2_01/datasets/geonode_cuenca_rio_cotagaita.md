---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Límites Cuenca"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra los límites de la Cuenca Cotagaita en el marco del Plan Director."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_cotagaita en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Límites Cuenca"
    alt_label:
      - "geonode:cuenca_rio_cotagaita"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87148
      sha256: "dee3fc1ff1b9acddd19807af2145ce6bdd9e83a0a5dc0f7b56b3d507d45856ac"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 222712
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53951
      sha256: "99597fb18876e8db95b4a4db2adbd031c9cb2ea67a930d7426eb9b0e471bc9dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370912, -21.375665, -65.415736, -20.295408]
---

# Plan Director Cuenca Río Cotagaita - Límites Cuenca

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra los límites de la Cuenca Cotagaita en el marco del Plan Director.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_cotagaita`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.370912, -21.375665, -65.415736, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_cotagaita`).
[^metadata]: Metadatos de geonode:cuenca_rio_cotagaita en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_cotagaita/datapackage.json`).
