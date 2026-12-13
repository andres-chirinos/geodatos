---
type: "Dataset"
title: "Municipios beneficiados por el Programa de reduccion del riesgo de desastres (PRRD)"
description: "Este mapa muestra a los municipios beneficiados por el Programa de reducción del riesgo de desastres - PRRD, que plantea fomentar la prevención, la sensibilización y el fortalecimiento de actores en mecanismos de reducción del riesgo de desastres. El programa viene ejecutando su tercera fase (2010-…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cosude"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cosude)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/metadata.json"
    title: "Metadatos de geonode:cosude en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios beneficiados por el Programa de reduccion del riesgo de desastres (PRRD)"
    alt_label:
      - "geonode:cosude"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cosude"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cosude/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10309057
      sha256: "adff90214066a4ec7ad0cb752e41f5f83f5f675fc6d382972bd8e15849c48fd2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cosude/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27119749
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cosude/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1928926
      sha256: "c0a3a171cbfb35a056db42d67ff9566a6bed0474c5a07ed4404dbb55a5a2cc97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645417, -22.905262, -57.455593, -9.668842]
---

# Municipios beneficiados por el Programa de reduccion del riesgo de desastres (PRRD)

Este mapa muestra a los municipios beneficiados por el Programa de reducción del riesgo de desastres - PRRD, que plantea fomentar la prevención, la sensibilización y el fortalecimiento de actores en mecanismos de reducción del riesgo de desastres. El programa viene ejecutando su tercera fase (2010-2014), enfozándose en mejorar la gobernabilidad local y reducir riesgos climáticos en la producción agrícola en los diferentes municipios del país.

## Ficha técnica

- **Capa original:** `geonode:cosude`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cosude`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cosude)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.645417, -22.905262, -57.455593, -9.668842]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cosude) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cosude`).
[^metadata]: Metadatos de geonode:cosude en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cosude/datapackage.json`).
