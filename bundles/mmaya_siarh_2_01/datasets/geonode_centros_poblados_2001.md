---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Centros Poblados 2001"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros poblados existentes en la cuenca del Rio Pampa Huari según CNPV 2001."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/metadata.json"
    title: "Metadatos de geonode:centros_poblados_2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Centros Poblados 2001"
    alt_label:
      - "geonode:centros_poblados_2001"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7997
      sha256: "d82ed7450426ae96377868e4e5003583ea2abb414d797bf3c281bf3f82e9c3ff"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25607
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29533
      sha256: "d7cf0afeb3d7508dd0f4ca92f1f6e721f2818db6c32cf73d2708e3b794fa565d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.961317, -19.674633, -65.666131, -19.301482]
---

# Plan Director Cuenca Río Pampa Huari – Centros Poblados 2001

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros poblados existentes en la cuenca del Rio Pampa Huari según CNPV 2001.

## Ficha técnica

- **Capa original:** `geonode:centros_poblados_2001`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-65.961317, -19.674633, -65.666131, -19.301482]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_2001`).
[^metadata]: Metadatos de geonode:centros_poblados_2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_2001/datapackage.json`).
