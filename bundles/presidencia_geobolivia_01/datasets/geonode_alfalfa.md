---
type: "Dataset"
title: "Producción de Alfalfa en el Departamento de La Paz"
description: "La producción de este cultivo en el Departamento se extiende desde la zona de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central. Se puede identificar claramente dos zonas potenciales de producción de este cultivo en el Departamento. La primera, se ubica al este de la zona d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alfalfa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_alfalfa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/metadata.json"
    title: "Metadatos de geonode:alfalfa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Alfalfa en el Departamento de La Paz"
    alt_label:
      - "geonode:alfalfa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_alfalfa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alfalfa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1051406
      sha256: "9ccebacc86c9e208a1eb0dec3edb90266bf152a4ecd3042e6c648ef2ea6a3c51"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alfalfa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2428916
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alfalfa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 203246
      sha256: "c1fdcd680dbbec127a2df090bf1e1a203cb67380a81438de12190ed19cd3f218"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -14.497991]
---

# Producción de Alfalfa en el Departamento de La Paz

La producción de este cultivo en el Departamento se extiende desde la zona de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central. Se puede identificar claramente dos zonas potenciales de producción de este cultivo en el Departamento. La primera, se ubica al este de la zona del Altiplano Central, mientras que la otra zona, se centra en los municipios circundantes al lago Titicaca desplazándose hacia el sur, en el Altiplano Norte. De los 66 municipios productores de alfalfa, 11 municipios tienen un potencial productivo que sobresalen a nivel departamental, estos municipios hacen el 83 % de la producción. A la cabeza se encuentra el municipio de San Pedro de Curahuara.

## Ficha técnica

- **Capa original:** `geonode:alfalfa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_alfalfa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alfalfa)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_alfalfa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alfalfa`).
[^metadata]: Metadatos de geonode:alfalfa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alfalfa/datapackage.json`).
