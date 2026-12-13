---
type: "Dataset"
title: "Mapa Distritos Municipales El Alto 2015"
description: "En el marco de la Ley 031 de Marco de Autonomías y Descentralización, y como instrumento aplicado a los espacios de planificación y gestión, la Distritación Municipal es el proceso de etapas sucesivas que busca organizar los distritos al interior del Municipio. La Distritación pretende accionar la…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/metadata.json"
    title: "Metadatos de geonode:elalto_distritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Distritos Municipales El Alto 2015"
    alt_label:
      - "geonode:elalto_distritos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22352
      sha256: "a0eddf234bd435d12c9000742a6f2e70fba7d015a55882817ade996cc2f5e42d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55288
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35983
      sha256: "e86e6a9c3dc14662b9583fee0e3229f341939d01df9094d048d5ac3ababd16ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.32013, -16.666984, -68.108265, -16.262662]
---

# Mapa Distritos Municipales El Alto 2015

En el marco de la Ley 031 de Marco de Autonomías y Descentralización, y como instrumento aplicado a los espacios de planificación y gestión, la Distritación Municipal es el proceso de etapas sucesivas que busca organizar los distritos al interior del Municipio. La Distritación pretende accionar la participación conjunta y coordinada del Gobierno Autónomo Municipal, las organizaciones comunitarias, los sectores de salud, educación y todos los estantes y habitantes del Municipio. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_distritos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.32013, -16.666984, -68.108265, -16.262662]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_distritos`).
[^metadata]: Metadatos de geonode:elalto_distritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_distritos/datapackage.json`).
