---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Establecimientos de Salud"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros de salud en la cuenca del rio pampa Huari clasificados según tipo de establecimiento. Tipo - Hospital de 3er nivel - Hospital de 2do nivel - Centro de salud"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/metadata.json"
    title: "Metadatos de geonode:centros_salud_cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Establecimientos de Salud"
    alt_label:
      - "geonode:centros_salud_cuenca"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4630
      sha256: "b90d689c14abd7e99bf2747701cd5aae398c6e51d361136690ab70e532e22e36"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11725
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23004
      sha256: "fcb306d8a1b9f12884aad01bd3017164958c5e870b80a493a5c35aee33f874a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.900778, -19.607479, -65.688553, -19.340307]
---

# Plan Director Cuenca Río Pampa Huari – Establecimientos de Salud

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los centros de salud en la cuenca del rio pampa Huari clasificados según tipo de establecimiento.
 Tipo
-	Hospital de 3er nivel
-	Hospital de 2do nivel
-	Centro de salud

## Ficha técnica

- **Capa original:** `geonode:centros_salud_cuenca`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 37
- **Extensión WGS84:** `[-65.900778, -19.607479, -65.688553, -19.340307]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_salud_cuenca`).
[^metadata]: Metadatos de geonode:centros_salud_cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_salud_cuenca/datapackage.json`).
