---
type: "Dataset"
title: "Mapa de manzanos: proyecto de catastro urbano de Mapiri - Bolivia 2012"
description: "El presente mapa toma como base el catastro urbano inmobiliario de Mapiri, registro en el cual se describen los bienes inmuebles urbanos (ubicación, dimensiones y uso) y sus propietarios, que se utiliza para establecer el monto de la contribución que se impone sobre los bienes inmuebles según su pr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/metadata.json"
    title: "Metadatos de geonode:manzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de manzanos: proyecto de catastro urbano de Mapiri - Bolivia 2012"
    alt_label:
      - "geonode:manzanas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_manzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38874
      sha256: "5b65ef177c07c2f6c9ab295ffc6af5ccc730be90f352f2d579f1476bd873c907"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90163
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24900
      sha256: "6a8d132ca0acbc628e6dcbcbf0e33b994db3863462149e58af4eeb193403505d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.234352, -15.3177, -68.213615, -15.308483]
---

# Mapa de manzanos: proyecto de catastro urbano de Mapiri - Bolivia 2012

El presente mapa toma como base el catastro urbano inmobiliario de Mapiri,  registro en el cual se describen los bienes inmuebles  urbanos (ubicación, dimensiones y uso) y sus propietarios, que se utiliza para establecer el monto de la contribución que se impone sobre los bienes inmuebles según su producción, su renta o su valor.En este caso se delimitaron únicamente los manzanos que componen el área urbana de Mapiri. Elaborado por el proyecto Catastro Urbano del Gobierno Autónomo Municipal de Mapiri (aprobado con Resolución Ministerial Nº 028 06/02/2009) a escala 1:1000.

## Ficha técnica

- **Capa original:** `geonode:manzanas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_manzanas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-68.234352, -15.3177, -68.213615, -15.308483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas`).
[^metadata]: Metadatos de geonode:manzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas/datapackage.json`).
