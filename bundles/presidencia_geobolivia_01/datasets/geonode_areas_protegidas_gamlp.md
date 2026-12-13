---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Áreas Protegidas"
description: "El mapa de Áreas Protegidas fue proporcionado por el SERNAP y corresponde mayormente áreas protegidas municipales y una a nivel Nacional. La mayor cantidad de áreas se localizan en el Municipio de La Paz. En total son 27 áreas protegidas de la Cuenca Alta del Río La Paz 2022. Este dato fue obtenido…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/metadata.json"
    title: "Metadatos de geonode:areas_protegidas_gamlp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Áreas Protegidas"
    alt_label:
      - "geonode:areas_protegidas_gamlp"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 279630
      sha256: "82ba60ba73c2ef3cf05dccd0efff7c61dc653f17419d6fbee86dabfb7eb172c7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 736734
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57246
      sha256: "5935790f8f9ff29ebd1e4d94038659959f60f98d7b41f1ed80d670b120dfe81c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166675, -16.590298, -67.74945, -16.09175]
---

# PDC Cuenca Alta del río La Paz - Áreas Protegidas

El mapa de Áreas Protegidas fue proporcionado por el SERNAP y corresponde mayormente áreas protegidas municipales y una a nivel Nacional. La mayor cantidad de áreas se localizan en el Municipio de La Paz. En total son 27 áreas protegidas de la Cuenca Alta del Río La Paz 2022. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:areas_protegidas_gamlp`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.166675, -16.590298, -67.74945, -16.09175]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_gamlp`).
[^metadata]: Metadatos de geonode:areas_protegidas_gamlp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_gamlp/datapackage.json`).
