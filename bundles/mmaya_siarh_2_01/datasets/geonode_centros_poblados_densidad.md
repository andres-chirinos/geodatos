---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Centros Poblados"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros poblados existentes en la cuenca del rio pampa Huari según CNPV 2012 y ajustado con trabajo de campo 2018. Habitantes 2012 3-85 86-170 171-313 314-506 507-817 817-176022"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/metadata.json"
    title: "Metadatos de geonode:centros_poblados_densidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Centros Poblados"
    alt_label:
      - "geonode:centros_poblados_densidad"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7895
      sha256: "b89138e73c3a2a2c8f16a2b6f9496c274ed47e74d4f15f476530cf60186bc9de"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22769
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29793
      sha256: "3c1e1dc29262730da25c29cd86effdc108ae73571f19d867966150fe25e812a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.961317, -19.674633, -65.666131, -19.300775]
---

# Plan Director Cuenca Río Pampa Huari – Centros Poblados

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros poblados existentes en la cuenca del rio pampa Huari según CNPV 2012 y ajustado con trabajo de campo 2018.

Habitantes 2012 
3-85
86-170
171-313
314-506
507-817
817-176022

## Ficha técnica

- **Capa original:** `geonode:centros_poblados_densidad`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-65.961317, -19.674633, -65.666131, -19.300775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_poblados_densidad`).
[^metadata]: Metadatos de geonode:centros_poblados_densidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_poblados_densidad/datapackage.json`).
