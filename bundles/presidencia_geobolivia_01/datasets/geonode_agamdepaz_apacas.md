---
type: "Dataset"
title: "Población Ganadera de Alpacas en el Departamento de La Paz"
description: "Las alpacas pesan entre 45 y 77 kg y su altura en la cruz es de 90 cm,3, No se utilizan como animales de carga, como las llamas. Han sido seleccionadas para la producción de fibra, cuyo diámetro varía de 12 a 28 micrómetros, las cuales son muy utilizadas para confeccionar prendas de excelente calid…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/metadata.json"
    title: "Metadatos de geonode:agamdepaz_apacas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Ganadera de Alpacas en el Departamento de La Paz"
    alt_label:
      - "geonode:agamdepaz_apacas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 939377
      sha256: "60be0fdc3c533da02fb3a020f04382cdd0d5bed20c766f5db5cf5fb08023a297"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2168892
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 170941
      sha256: "bcf9500d628145ad4c65cd0b1aa184113dbdd6b2246c9b8c40a3b63345c4b1fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -67.035434, -14.497991]
---

# Población Ganadera de Alpacas en el Departamento de La Paz

Las alpacas pesan entre 45 y 77 kg y su altura en la cruz es de 90 cm,3, No se utilizan como animales de carga, como las llamas. Han sido seleccionadas para la producción de fibra, cuyo diámetro varía de 12 a 28 micrómetros, las cuales son muy utilizadas para confeccionar prendas de excelente calidad.

## Ficha técnica

- **Capa original:** `geonode:agamdepaz_apacas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-69.645246, -18.046856, -67.035434, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_apacas`).
[^metadata]: Metadatos de geonode:agamdepaz_apacas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_apacas/datapackage.json`).
