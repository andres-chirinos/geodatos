---
type: "Dataset"
title: "Municipios de intervención FONADIN, Bolivia 2020"
description: "El mapa muestra los 52 municipios donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), en base a los programas de apoyo: Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial de Seguridad Ali…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/metadata.json"
    title: "Metadatos de geonode:municipios_fonadin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios de intervención FONADIN, Bolivia 2020"
    alt_label:
      - "geonode:municipios_fonadin"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1191895
      sha256: "2f8f6981e5ea44262504509d0d294166ce1011e4e4a7f30bc3c385c030fb2b27"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3125611
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231155
      sha256: "c6e9558b5d177f5c2978fec06b2b4fdbcb813d27a89c23a8f63a75764fc7b185"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115624, -19.085892, -64.234106, -14.922]
---

# Municipios de intervención FONADIN, Bolivia 2020

El mapa muestra los 52 municipios donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), en base a los programas de apoyo: Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria APS-SA, abarcando 5 departamentos: La Paz Cochabamba, Oruro, Potosí y Chuquisaca. Información obtenida del FONADIN a diciembre del 2020

## Ficha técnica

- **Capa original:** `geonode:municipios_fonadin`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-68.115624, -19.085892, -64.234106, -14.922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_fonadin`).
[^metadata]: Metadatos de geonode:municipios_fonadin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_fonadin/datapackage.json`).
