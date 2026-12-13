---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Zonas Turísticas"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las zonas turísticas, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/metadata.json"
    title: "Metadatos de geonode:zonas_turisticas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Zonas Turísticas"
    alt_label:
      - "geonode:zonas_turisticas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35531
      sha256: "2c509af93744b2dd925a2c7e7f82caec26458384b7e75eb75a64a67cfe63e547"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89602
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32791
      sha256: "30101aea3f6942c761d7e785b5b3dde476bbd76126115e98a6ca303b9ad96cb3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.365231, -18.500622, -63.481074, -17.826878]
---

# Plan Director Cuenca Río Yapacaní - Zonas Turísticas

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las zonas turísticas, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:zonas_turisticas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-64.365231, -18.500622, -63.481074, -17.826878]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_zonas_turisticas`).
[^metadata]: Metadatos de geonode:zonas_turisticas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_zonas_turisticas/datapackage.json`).
