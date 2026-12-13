---
type: "Dataset"
title: "Radio bases de telefonía movil de la Empresa Nacional de Telecomunicaciones - ENTEL Bolivia_ 2012"
description: "Información geográfica que muestra la distribución espacial de estaciones base de servicio móvil de la Empresa Nacional de Telecomunicaciones (ENTEL) en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite informac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entel2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_entel2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/metadata.json"
    title: "Metadatos de geonode:entel2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radio bases de telefonía movil de la Empresa Nacional de Telecomunicaciones - ENTEL Bolivia_ 2012"
    alt_label:
      - "geonode:entel2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_entel2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entel2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 141317
      sha256: "6649ec0413aada1caa32db4beeb861a410cd821b94a58af7147a72c201ca6c9e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entel2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 902665
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entel2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93290
      sha256: "1eb2571f326ddfa3ad7b931366c840d512dcb9372b507fe9f79e12de4fd308a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.557278, -22.734111, -57.718333, -10.338583]
---

# Radio bases de telefonía movil de la Empresa Nacional de Telecomunicaciones - ENTEL Bolivia_ 2012

Información geográfica que muestra la distribución espacial de estaciones base de servicio móvil de la Empresa Nacional de Telecomunicaciones (ENTEL) en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, además de monitorear la comunicación de los usuarios. Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:entel2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_entel2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entel2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1488
- **Extensión WGS84:** `[-69.557278, -22.734111, -57.718333, -10.338583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_entel2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entel2012`).
[^metadata]: Metadatos de geonode:entel2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entel2012/datapackage.json`).
