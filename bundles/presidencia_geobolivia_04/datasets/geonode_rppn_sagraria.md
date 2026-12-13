---
type: "Dataset"
title: "Mapa de reserva privada patrimonio natural - Superintendencia Agraria_ 2002"
description: "El presente mapa representa las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Plan…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/metadata.json"
    title: "Metadatos de geonode:rppn_sagraria en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de reserva privada patrimonio natural - Superintendencia Agraria_ 2002"
    alt_label:
      - "geonode:rppn_sagraria"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89183
      sha256: "82ed13496b2b836f0c6eed948d947ad2178952203aef6fafb7ff65c63fca52bb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 188639
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40704
      sha256: "edc162e43fe196a44c6b1b0701d15ec1ac3a7688ef53f0da58cb892cae3a47ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.545295, -22.241791, -60.315284, -12.519177]
---

# Mapa de reserva privada patrimonio natural - Superintendencia Agraria_ 2002

El presente mapa representa las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rppn_sagraria`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-68.545295, -22.241791, -60.315284, -12.519177]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sagraria`).
[^metadata]: Metadatos de geonode:rppn_sagraria en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sagraria/datapackage.json`).
