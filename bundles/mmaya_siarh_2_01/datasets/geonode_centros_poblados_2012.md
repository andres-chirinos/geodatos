---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Centros Poblados 2012"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros poblados existentes en la cuenca del rio pampa Huari según CNPV 2012 y ajustado con trabajo de campo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/metadata.json"
    title: "Metadatos de geonode:centros_poblados_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Centros Poblados 2012"
    alt_label:
      - "geonode:centros_poblados_2012"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5898
      sha256: "6ad4b40066a0f34c45b6b85035ef014c08613c576727f9b237daeec6b1d0cbfc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15903
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23988
      sha256: "8a91d99adb64927cd86c066b2ff2e7d3506d89457a5060e8d536dea1b721d5d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.961406, -19.674361, -65.666131, -19.30053]
---

# Plan Director Cuenca Río Pampa Huari – Centros Poblados 2012

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros poblados existentes en la cuenca del rio pampa Huari según CNPV 2012 y ajustado con trabajo de campo 2018.

## Ficha técnica

- **Capa original:** `geonode:centros_poblados_2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-65.961406, -19.674361, -65.666131, -19.30053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2012`).
[^metadata]: Metadatos de geonode:centros_poblados_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2012/datapackage.json`).
