---
type: "Dataset"
title: "Radio bases de telefonía móvil de la Empresa NUEVATEL_ 2024"
description: "Información geográfica de la distribución espacial de estaciones base de la empresa telefónica NUEVATEL en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/metadata.json"
    title: "Metadatos de geonode:radio_base_telefonia_movil_nuevatel en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radio bases de telefonía móvil de la Empresa NUEVATEL_ 2024"
    alt_label:
      - "geonode:radio_base_telefonia_movil_nuevatel"
      - "geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2461599
      sha256: "fb0e5a68c2adf0e33c17b67e08df58e4468eb15db1cf13c21fddd96f9fc26afa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5068358
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 212344
      sha256: "9e413ef7cfd687b1df6eb405fa9e8285c480e984f39408e760b0a37ff987d87b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Radio bases de telefonía móvil de la Empresa NUEVATEL_ 2024

Información geográfica de la distribución espacial de estaciones base de la empresa telefónica NUEVATEL en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, Además de monitorear la comunicación de los usuarios.  Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte. Información disponible a noviembre de 2024.

## Ficha técnica

- **Capa original:** `geonode:radio_base_telefonia_movil_nuevatel`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radio_base_telefonia_movil_nuevatel`).
[^metadata]: Metadatos de geonode:radio_base_telefonia_movil_nuevatel en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_base_telefonia_movil_nuevatel/datapackage.json`).
