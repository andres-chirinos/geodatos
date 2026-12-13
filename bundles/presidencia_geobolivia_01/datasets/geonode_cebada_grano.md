---
type: "Dataset"
title: "Producción de Cebada en Grano en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas del Altiplano Norte y la zona del Altiplano Central del Departamento. La zona de producción potencial de cebada en grano, se extiende desde los municipios circundantes al lago Titicaca, zona central del Altiplano Norte, hacia el su…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/metadata.json"
    title: "Metadatos de geonode:cebada_grano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Cebada en Grano en el Departamento de La Paz"
    alt_label:
      - "geonode:cebada_grano"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1155529
      sha256: "bb736e8c49f6db3a4a2a5c67ba8d53bf08333741c96b7f7dcbaff52b03775d62"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2724390
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221026
      sha256: "90da4037616c9f0f9c8f95b4c7e426febca4207317a3bf9018c7b0dd1de702ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -14.497991]
---

# Producción de Cebada en Grano en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas del Altiplano Norte y la zona del Altiplano Central del Departamento. La zona de producción potencial de cebada en grano, se extiende desde los municipios circundantes al lago Titicaca, zona central del Altiplano Norte, hacia el sur, municipios dentro de la zona del Altiplano Central. Esta zona tiene el mayor potencial de producción de este cultivo, pues se extiende casi a la totalidad de sus municipios. Los municipios de Viacha, Pucarani y Calamarca sobresalen como municipios con mayor producción, pero solo llegan al 26%. Esto se debe a que la distribución de la producción está en la buena cantidad de municipios que producen este cultivo, 73 de los 87 municipios del departamento.

## Ficha técnica

- **Capa original:** `geonode:cebada_grano`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 73
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cebada_grano`).
[^metadata]: Metadatos de geonode:cebada_grano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebada_grano/datapackage.json`).
