---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Áreas forestales Rural"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las áreas forestales que existe en la cuenca del rio pampa Huari, clasificados según tipo: área forestal rural."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/metadata.json"
    title: "Metadatos de geonode:areas_forestales_rural_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Áreas forestales Rural"
    alt_label:
      - "geonode:areas_forestales_rural_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8542
      sha256: "af1e58cffda1b8528de6554cf01330166b2b26b81545b4abab1a03bf64a1314d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21223
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22221
      sha256: "49c8a3cab84fc423f637660c40392d03b82cccc2e69f0dd8fb6ad9ec8d1dfa3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.884817, -19.609129, -65.730325, -19.451251]
---

# Plan Director Cuenca Río Pampa Huari – Áreas forestales Rural

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las áreas forestales que existe en la cuenca del rio pampa Huari, clasificados según tipo: área forestal rural.

## Ficha técnica

- **Capa original:** `geonode:areas_forestales_rural_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.884817, -19.609129, -65.730325, -19.451251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_rural_disolv`).
[^metadata]: Metadatos de geonode:areas_forestales_rural_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_rural_disolv/datapackage.json`).
