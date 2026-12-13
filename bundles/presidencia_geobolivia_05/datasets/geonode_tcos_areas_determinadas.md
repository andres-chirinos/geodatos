---
type: "Dataset"
title: "Mapa de tierras comunitarias de origen en Bolivia_ 2005"
description: "El mapa presenta la distribución y delimitación de las Tierras Comunitarias de Origen (TCO), siendo una modalidad de propiedad agraria reconocida por la Constitución de 1994, donde pueblos campesinos y comunidades indígenas desarrollan sistemas de organización económica, social y cultural comunitar…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/metadata.json"
    title: "Metadatos de geonode:tcos_areas_determinadas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de tierras comunitarias de origen en Bolivia_ 2005"
    alt_label:
      - "geonode:tcos_areas_determinadas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4550710
      sha256: "85f9009ef37777934b6dd1a8330c68410302a2495e40e0c0fc2a7cec47ab37d9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9431567
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 444201
      sha256: "e8ebea44e1a0fd3c88d377f16496afc4c85b298b276839e87b6c00b63d125fab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -22.906669, -57.676338, -10.900933]
---

# Mapa de tierras comunitarias de origen en Bolivia_ 2005

El mapa presenta la distribución y delimitación de las Tierras Comunitarias de Origen (TCO), siendo una modalidad de propiedad agraria reconocida por la Constitución de 1994, donde pueblos campesinos y comunidades indígenas desarrollan sistemas de organización económica, social y cultural comunitarios en Bolivia. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID), en el año 2005 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:tcos_areas_determinadas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 245
- **Extensión WGS84:** `[-69.567822, -22.906669, -57.676338, -10.900933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tcos_areas_determinadas`).
[^metadata]: Metadatos de geonode:tcos_areas_determinadas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tcos_areas_determinadas/datapackage.json`).
