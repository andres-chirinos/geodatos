---
type: "Dataset"
title: "Mapa de amenaza por sequia de Achacachi_ 2012"
description: "El mapa presenta el grado de amenaza por sequía del Municipio de Achacachi, identificada como un periodo de larga duración sin lluvia que daña el cultivo y reduce significativamente los rendimientos económicos de la región. La sequía comienza cuando se agota el agua disponible del suelo en la zona…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/metadata.json"
    title: "Metadatos de geonode:amenaza_sequiawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza por sequia de Achacachi_ 2012"
    alt_label:
      - "geonode:amenaza_sequiawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 345833
      sha256: "92167641759e4b48d29a6ba8ccb6cba7624a019665ec1149392ccc593f78542f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 683804
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80951
      sha256: "757995b5f524ef1047cf871d34be2824ba242aca760c66df792d9c19df084f40"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904465, -16.220209, -68.493383, -15.853403]
---

# Mapa de amenaza por sequia de Achacachi_ 2012

El mapa presenta el grado de amenaza por sequía del Municipio de Achacachi, identificada como un periodo de larga duración sin lluvia que daña el cultivo y reduce significativamente los rendimientos económicos de la región. La sequía comienza cuando se agota el agua disponible del suelo en la zona de la raíz, poniendo en riesgo la producción del municipio, para ello se contrastan datos de precipitación pluvial y temperatura media, identificando dos categorías de amenaza: Baja y Muy baja. Elaborado por el programa de Promoción de la Sustentabilidad y Conocimientos Compartidos - PROSUCO con intervención del Programa de Reducción de Riesgos y Desastres PRRD III componente 2, en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequiawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.904465, -16.220209, -68.493383, -15.853403]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequiawgs84`).
[^metadata]: Metadatos de geonode:amenaza_sequiawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequiawgs84/datapackage.json`).
