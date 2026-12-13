---
type: "Dataset"
title: "Puestos de control SENASAG La Paz - Bolivia"
description: "La información gráfica muestra los puestos de control del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Aliementaria (SENASAG) distrital La Paz. Estos puestos de control son utilizados para realizar la protección sanitaria del patrimonio agropecuario y forestal a través de la inspección de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_senasag"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_senasag)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/metadata.json"
    title: "Metadatos de geonode:senasag en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puestos de control SENASAG La Paz - Bolivia"
    alt_label:
      - "geonode:senasag"
      - "geodatosbolivia_presidencia_geobolivia_geonode_senasag"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_senasag/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3398
      sha256: "5ec4098bd5a19c0738de0c33a3534d4c35a107ab1c5ddd5db329362238154896"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_senasag/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3368
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_senasag/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18451
      sha256: "3116682173246db6ad3f6e93beb2b3ac226826096a4fb892fb96bb8546b3291b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.03589, -17.33537, -67.251558, -13.76905]
---

# Puestos de control SENASAG La Paz - Bolivia

La información gráfica muestra los puestos de control del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Aliementaria (SENASAG) distrital La Paz. Estos puestos de control son utilizados para realizar la protección sanitaria del patrimonio agropecuario y forestal a través de la inspección de los productos pecuarios y agrícolas. Elaborado por SENASAG regional La Paz en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:senasag`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_senasag`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_senasag)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-69.03589, -17.33537, -67.251558, -13.76905]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_senasag) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_senasag`).
[^metadata]: Metadatos de geonode:senasag en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_senasag/datapackage.json`).
