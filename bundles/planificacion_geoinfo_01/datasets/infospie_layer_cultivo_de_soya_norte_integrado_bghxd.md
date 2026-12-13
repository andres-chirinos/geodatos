---
type: "Dataset"
title: "Cultivo de soya Norte Integrado"
description: "El mapa muestra las estimaciones de superficie de cultivos priorizados de Soya a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/metadata.json"
    title: "Metadatos de infospie:layer_cultivo_de_soya_norte_integrado_bghxd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivo de soya Norte Integrado"
    alt_label:
      - "infospie:layer_cultivo_de_soya_norte_integrado_bghxd"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2819740
      sha256: "cc92faee38bc62a93f7de3414da899cd69b1ec7c4c753a95823165b0169c61ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6785175
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1328193
      sha256: "ba08d95f3a4aee6b657dbd622e6255cda11fece440954651408a3a830579873e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.118479, -18.133215, -61.375133, -15.915103]
---

# Cultivo de soya Norte Integrado

El mapa muestra las estimaciones de superficie de cultivos priorizados de Soya a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP

## Ficha técnica

- **Capa original:** `infospie:layer_cultivo_de_soya_norte_integrado_bghxd`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-64.118479, -18.133215, -61.375133, -15.915103]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivo_de_soya_norte_integrado_bghxd`).
[^metadata]: Metadatos de infospie:layer_cultivo_de_soya_norte_integrado_bghxd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivo_de_soya_norte_integrado_bghxd/datapackage.json`).
