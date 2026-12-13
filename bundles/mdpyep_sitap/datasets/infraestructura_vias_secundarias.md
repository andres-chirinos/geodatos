---
type: "Dataset"
title: "Vias_Secundarias"
description: "Capa vectorial infraestructura:Vias_Secundarias de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/metadata.json"
    title: "Metadatos de infraestructura:Vias_Secundarias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vias_Secundarias"
    alt_label:
      - "infraestructura:Vias_Secundarias"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3430576
      sha256: "bf8df7484c42c172f46916fdd08692fcf041494ee21576a1f4066c4d27128c6e"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18321911
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2607397
      sha256: "6cb96be5c684bd4d32b0b3d0118fecf184e94f30c400fb4600b7febb88719143"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.622307, -22.902767, -57.464722, -9.937375]
---

# Vias_Secundarias

Capa vectorial infraestructura:Vias_Secundarias de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Vias_Secundarias`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32097
- **Extensión WGS84:** `[-69.622307, -22.902767, -57.464722, -9.937375]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_vias_secundarias`).
[^metadata]: Metadatos de infraestructura:Vias_Secundarias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_secundarias/datapackage.json`).
