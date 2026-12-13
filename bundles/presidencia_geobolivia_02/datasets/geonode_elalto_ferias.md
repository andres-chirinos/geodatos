---
type: "Dataset"
title: "Localización de Ferias Municipio El Alto 2015"
description: "Este mapa muestra la localización de las Ferias reguladas por el Gobierno Autónomo Municipal de El Alto, registradas hasta el año 2012, los asentamientos en vía pública (Ferias) en diferentes zonas y distritos, donde existe la compra y venta de todo tipo de productos, es una de las actividades de m…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/metadata.json"
    title: "Metadatos de geonode:elalto_ferias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Ferias Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_ferias"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19437
      sha256: "5e854ab8b104d32049a5a29e0cd81a93d311a8884ce11fdb0b8774bc7263efe1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42709
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27035
      sha256: "d45b733c489dd4907378f20820772fff33854b4f279146ce419d51ca224fd772"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.248268, -16.566955, -68.150049, -16.4801]
---

# Localización de Ferias Municipio El Alto 2015

Este mapa muestra la localización de las Ferias reguladas por el Gobierno Autónomo Municipal de El Alto, registradas hasta el año 2012, los asentamientos en vía pública (Ferias) en diferentes zonas y distritos, donde existe la compra y venta de todo tipo de productos, es una de las actividades de mayor representación en cuanto al comercio informal en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_ferias`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-68.248268, -16.566955, -68.150049, -16.4801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_ferias`).
[^metadata]: Metadatos de geonode:elalto_ferias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_ferias/datapackage.json`).
