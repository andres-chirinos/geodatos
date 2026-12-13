---
type: "Dataset"
title: "Radio bases de telefonía movil de la Empresa TELECEL Bolivia_ 2012"
description: "El mapa muestra la distribución espacial de estaciones base de la empresa telefónica TELECEL (servicio móvil de TIGO) en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tigo2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tigo2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/metadata.json"
    title: "Metadatos de geonode:tigo2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radio bases de telefonía movil de la Empresa TELECEL Bolivia_ 2012"
    alt_label:
      - "geonode:tigo2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tigo2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tigo2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 97855
      sha256: "f87236c421945e354d42dc45e6798a6a69dedb21945601a9c6a697ec8a237bc5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tigo2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 522136
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tigo2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63964
      sha256: "444162c388aca32ce95645bd1ef0052a3d78d031c3330600333db8ae747d8702"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4439, -22.725167, -57.713333, -10.811778]
---

# Radio bases de telefonía movil de la Empresa TELECEL Bolivia_ 2012

El mapa muestra la distribución espacial de estaciones base de la empresa telefónica TELECEL (servicio móvil de TIGO) en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, además de monitorear la comunicación de los usuarios. Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:tigo2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tigo2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tigo2012)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 873
- **Extensión WGS84:** `[-69.4439, -22.725167, -57.713333, -10.811778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tigo2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tigo2012`).
[^metadata]: Metadatos de geonode:tigo2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tigo2012/datapackage.json`).
