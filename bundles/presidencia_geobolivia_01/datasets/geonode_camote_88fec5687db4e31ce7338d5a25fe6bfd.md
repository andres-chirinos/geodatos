---
type: "Dataset"
title: "Producción de Camote en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios de la Amazonia y municipios de los Yungas del Norte d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/metadata.json"
    title: "Metadatos de geonode:camote_88fec5687db4e31ce7338d5a25fe6bfd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Camote en el Departamento de La Paz"
    alt_label:
      - "geonode:camote_88fec5687db4e31ce7338d5a25fe6bfd"
      - "geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 841373
      sha256: "943c74ebf98dfd31eaf11dcc76c4df48d920ff409730bb0843c03b2d55540242"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1939043
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 126066
      sha256: "fc476723ed72214cc069404e85c18ba33aa4f17e68527d9f260201255437642c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.375545, -66.732113, -11.849681]
---

# Producción de Camote en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios de la Amazonia y municipios de los Yungas del Norte donde estas las áreas con mayor producción de este cultivo. Dentro los cinco primeros municipios con mayor producción están Inquisivi, Tacacoma Palca, Palos Blancos y Appolo, haciendo más del 54% de la producción total en el departamento.

## Ficha técnica

- **Capa original:** `geonode:camote_88fec5687db4e31ce7338d5a25fe6bfd`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.211963, -17.375545, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd`).
[^metadata]: Metadatos de geonode:camote_88fec5687db4e31ce7338d5a25fe6bfd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camote_88fec5687db4e31ce7338d5a25fe6bfd/datapackage.json`).
