---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Indice Aridez"
description: "PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante del indice aridez en el área de la cuenca, en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/metadata.json"
    title: "Metadatos de geonode:indice_aridez_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Indice Aridez"
    alt_label:
      - "geonode:indice_aridez_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10005
      sha256: "509799e4f604ad5501d5c2737dbd9cb299cf8905f556fc1fc0a191d164a93ae6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17061
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30268
      sha256: "aee3c8acbf22cfb11e99b0eebd1b983aa973c89741706acb9a89c6a828a96d10"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.319899, -21.518774, -65.656739, -21.062108]
---

# Plan Director Cuenca Río Tupiza – Indice Aridez

PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante del indice aridez en el área de la cuenca, en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:indice_aridez_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.319899, -21.518774, -65.656739, -21.062108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez_1`).
[^metadata]: Metadatos de geonode:indice_aridez_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez_1/datapackage.json`).
