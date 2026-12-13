---
type: "Dataset"
title: "Localización de Oficinas del Instituto Nacional de Reforma Agraria (INRA) Bolivia. 2017"
description: "Este mapa localiza las oficinas departamentales, nacional y otras del Instituto Nacional de Reforma Agraria (INRA) en el territorio nacional. El Instituto Nacional de Reforma Agraria INRA es una entidad pública descentralizada del Ministerio de Desarrollo Rural y Tierras, con jurisdicción nacional,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/metadata.json"
    title: "Metadatos de geonode:oficina_inra2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Oficinas del Instituto Nacional de Reforma Agraria (INRA) Bolivia. 2017"
    alt_label:
      - "geonode:oficina_inra2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4516
      sha256: "60847773f0e5d743858e7f1201161bcddfbd9ed6b9f947e659691466553861cc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4669
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19837
      sha256: "99dc672e2896df73e8fb36a3979a7a069d57a72dbb8cb4001d8907330af3b8bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7635, -21.536, -63.1694, -11.024]
---

# Localización de Oficinas del Instituto Nacional de Reforma Agraria (INRA) Bolivia. 2017

Este mapa localiza las oficinas departamentales, nacional y otras del Instituto Nacional de Reforma Agraria (INRA) en el territorio nacional. El Instituto Nacional de Reforma Agraria INRA es una entidad pública descentralizada del Ministerio de Desarrollo Rural y Tierras, con jurisdicción nacional, personalidad jurídica y patrimonio propio. Es el órgano técnico - ejecutivo encargado de dirigir, coordinar y ejecutar las políticas establecidas por el Servicio Nacional de Reforma Agraria (Art. 17 de la Ley No 1715). Es el organismo responsable de planificar, ejecutar y consolidar el proceso de reforma agraria en el país. Datos actualizados agosto del año 2017.

## Ficha técnica

- **Capa original:** `geonode:oficina_inra2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.7635, -21.536, -63.1694, -11.024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017`).
[^metadata]: Metadatos de geonode:oficina_inra2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017/datapackage.json`).
