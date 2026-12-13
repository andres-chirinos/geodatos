---
type: "Dataset"
title: "Mapa Área Urbana y Rural Municipio El Alto 2015"
description: "El mapa muestra una forma de clasificar el espacio geográfico, diferenciando dos áreas Urbana y Rural del Municipio de El Alto, la primera se caracteriza por contar con mayor número de población en relación a la segunda. Información obtenida del Altas Geográfico del Municipio de El Alto presentado…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/metadata.json"
    title: "Metadatos de geonode:elalto_urbano_rural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Área Urbana y Rural Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_urbano_rural"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10707
      sha256: "3f2715fab4bad4074865b8477fcba75e7a79be8fd1eae6ab7fc37a91789cd5ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19434
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27450
      sha256: "2a8189183508d2606c04bf872bc9b2bb3b5e432c9e7ed18fc5a4df790fb8b4a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.320132, -16.666984, -68.108265, -16.262656]
---

# Mapa Área Urbana y Rural Municipio El Alto 2015

El mapa muestra una forma de clasificar el espacio geográfico, diferenciando dos áreas Urbana y Rural del Municipio de El Alto, la primera se caracteriza por contar con mayor número de población en relación a la segunda. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_urbano_rural`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.320132, -16.666984, -68.108265, -16.262656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbano_rural`).
[^metadata]: Metadatos de geonode:elalto_urbano_rural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbano_rural/datapackage.json`).
