---
type: "Dataset"
title: "Mapa de reserva privada patrimonio natural - Superintendencia Forestal_ Bolivia 2002"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/metadata.json"
    title: "Metadatos de geonode:rppn_sforestal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de reserva privada patrimonio natural - Superintendencia Forestal_ Bolivia 2002"
    alt_label:
      - "geonode:rppn_sforestal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39044
      sha256: "719455e30d952a9cff616c85ed96e9244a8f2a64866ed165ff72fd5b46f180f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 77999
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36963
      sha256: "d654f94bc7b9e2dbdd8ac091373ab89cb49a5f3dfafa24e7692c48c6fff1aff2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.799786, -22.241791, -60.315284, -15.897554]
---

# Mapa de reserva privada patrimonio natural - Superintendencia Forestal_ Bolivia 2002

El presente mapa representa las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rppn_sforestal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-64.799786, -22.241791, -60.315284, -15.897554]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rppn_sforestal`).
[^metadata]: Metadatos de geonode:rppn_sforestal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rppn_sforestal/datapackage.json`).
