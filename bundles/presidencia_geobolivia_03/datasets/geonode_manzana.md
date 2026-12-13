---
type: "Dataset"
title: "Producción de Manzana en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte, los Valles Cerrados y parte del Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este. Las zonas de producción se van extend…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/metadata.json"
    title: "Metadatos de geonode:manzana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Manzana en el Departamento de La Paz"
    alt_label:
      - "geonode:manzana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_manzana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 759294
      sha256: "ec64c3df8fcbb1e2ac51cd6442b70a67d18156f9aeb963dc1ea26a6b17eb0a95"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1662324
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110868
      sha256: "942a9c5c888678dd498e06bd6588be77dcc800b641f4f0849663e6e0ced89908"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.63193, -66.732113, -11.849681]
---

# Producción de Manzana en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte, los Valles Cerrados y parte del Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este. Las zonas de producción se van extendiendo hacia el nor-oeste de la zona de los Valles Cerrados, hacia el oeste y este de la zona de los Yungas del Norte. Los municipios de Sapahaqui, Luribay y Palca representan a los municipios con mayor producción de Mandarina, con 81% del total. El municipio que sobresale por su producción es Sapahaqui que alcanza el 57% de producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:manzana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_manzana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-69.211963, -17.63193, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzana`).
[^metadata]: Metadatos de geonode:manzana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzana/datapackage.json`).
