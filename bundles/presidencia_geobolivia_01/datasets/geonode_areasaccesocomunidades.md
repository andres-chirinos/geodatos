---
type: "Dataset"
title: "Mapa de áreas de acceso por comunidades censadas en el 2001_ Bolivia 2012"
description: "Este mapas presenta las área de acceso es decir polígonos en función de las comunidades, sobre los cuales se trabajaron, tomando en cuenta que la accesibilidad se mide por la conectividad que existe entre comunidades. Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunid…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/metadata.json"
    title: "Metadatos de geonode:areasaccesocomunidades en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas de acceso por comunidades censadas en el 2001_ Bolivia 2012"
    alt_label:
      - "geonode:areasaccesocomunidades"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10417569
      sha256: "c68d8700cee05856610fc212b1647b09a1b2327bf84d4b9622344161846b675a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47169238
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5113609
      sha256: "2b90bb9479410db12fbfa2f6644faa4de73ccaa91557c03c4a2b4e51a6e753d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642887, -22.903357, -57.454568, -9.66996]
---

# Mapa de áreas de acceso por comunidades censadas en el 2001_ Bolivia 2012

Este mapas presenta las área de acceso es decir polígonos en función de las comunidades, sobre los cuales se trabajaron, tomando en cuenta que la accesibilidad se mide por la conectividad que existe entre comunidades. Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesibilidad según Boillat 2012

## Ficha técnica

- **Capa original:** `geonode:areasaccesocomunidades`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13856
- **Extensión WGS84:** `[-69.642887, -22.903357, -57.454568, -9.66996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades`).
[^metadata]: Metadatos de geonode:areasaccesocomunidades en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades/datapackage.json`).
