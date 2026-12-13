---
type: "Dataset"
title: "Distritos y Macrodistritos de las ciudades de La Paz y El Alto"
description: "El presente mapa representa la división distrital del municipio de El Alto y por macrodistritos al municipio de La Paz. Debido a que la ciudad de El Alto no tiene una división por macrodistritos y por el tamaño de estos es que se tiene esta división político administrativa. Elaborado por el Program…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/metadata.json"
    title: "Metadatos de geonode:distritos_macrodistritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos y Macrodistritos de las ciudades de La Paz y El Alto"
    alt_label:
      - "geonode:distritos_macrodistritos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21280
      sha256: "8c3de403b7b01099de3ab9f64278f1ebb4bfb2704cfccdc64e13f795a163aeb0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51339
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40127
      sha256: "98968d83f28a3b52cc3c61219e2c622d325738ccf4019e8b1664a3db255320b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.304961, -16.634489, -67.623439, -15.766181]
---

# Distritos y Macrodistritos de las ciudades de La Paz y El Alto

El presente mapa representa la división distrital del municipio de El Alto y por macrodistritos al municipio de La Paz. Debido a que la ciudad de El Alto no tiene una división por macrodistritos y por el tamaño de estos es que se tiene esta división político administrativa. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD).

## Ficha técnica

- **Capa original:** `geonode:distritos_macrodistritos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.304961, -16.634489, -67.623439, -15.766181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_macrodistritos`).
[^metadata]: Metadatos de geonode:distritos_macrodistritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_macrodistritos/datapackage.json`).
