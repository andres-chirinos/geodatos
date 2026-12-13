---
type: "Dataset"
title: "Producción de Braquiaria en el Departamento de La Paz"
description: "La producción de este cultivo en el Departamento se extiende desde la zona de la Amazonia, los Yungas del Norte y Valles Cerrados. La zona de producción de este cultivo se extiende desde el norte de la zona de los Yungas del Norte, hasta la Amazonia, donde está la zona con mayor potencial productiv…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_braquiaria"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_braquiaria)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/metadata.json"
    title: "Metadatos de geonode:braquiaria en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Braquiaria en el Departamento de La Paz"
    alt_label:
      - "geonode:braquiaria"
      - "geodatosbolivia_presidencia_geobolivia_geonode_braquiaria"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_braquiaria/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 698300
      sha256: "17c04f67da1e6ba950952f984dcb29b3e6cd7946fb55a172ef7a20334ce71b62"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_braquiaria/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1567720
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_braquiaria/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100794
      sha256: "d5479655251438b8507c22a099d4860c14a6c825ba50f60fadc8631089b4cd6c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Braquiaria en el Departamento de La Paz

La producción de este cultivo en el Departamento se extiende desde la zona de la Amazonia, los Yungas del Norte y Valles Cerrados. La zona de producción de este cultivo se extiende desde el norte de la zona de los Yungas del Norte, hasta la Amazonia, donde está la zona con mayor potencial productivo de este cultivo. Los municipios de Teoponte, Ixiamas, Guanay, San Buenaventura, Alto Beni, Apolo, Mapiri, representan los municipios con mayor superficie de Branquiaria, haciendo aproximadamente el 88 %. del total. Sobresalen con datos considerables los municipios de Teoponte e Ixiamas como los principales productores de este cultivo.

## Ficha técnica

- **Capa original:** `geonode:braquiaria`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_braquiaria`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_braquiaria)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_braquiaria) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_braquiaria`).
[^metadata]: Metadatos de geonode:braquiaria en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_braquiaria/datapackage.json`).
