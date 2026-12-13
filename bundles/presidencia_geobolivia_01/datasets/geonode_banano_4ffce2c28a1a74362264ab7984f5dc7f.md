---
type: "Dataset"
title: "Producción de Banano en el Departamento de La Paz"
description: "La producción de este cultivo en el Departamento se extiende desde la zona de la Amazonia, los Yungas del Norte y Valles Cerrados. Si bien la producción de banano se distribuye de manera general en las zonas de la Amazonia y los Yungas del Norte, la zona con mayor producción se ubica al este de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/metadata.json"
    title: "Metadatos de geonode:banano_4ffce2c28a1a74362264ab7984f5dc7f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Banano en el Departamento de La Paz"
    alt_label:
      - "geonode:banano_4ffce2c28a1a74362264ab7984f5dc7f"
      - "geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 756957
      sha256: "6b40f032f0617b92dd0171d35bcb37ae937098d6061f37528a7473f245500569"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1853588
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117259
      sha256: "6194774e0f626ca2c84f41fe4f4bca88d758bf367cc436d6b3cd654911400011"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Banano en el Departamento de La Paz

La producción de este cultivo en el Departamento se extiende desde la zona de la Amazonia, los Yungas del Norte y Valles Cerrados. Si bien la producción de banano se distribuye de manera general en las zonas de la Amazonia y los Yungas del Norte, la zona con mayor producción se ubica al este de los Yungas del Norte. Los municipios de Alto Beni, Palos Blancos, Teoponte y Caranavi, son los cuatro municipios con mayor producción de este cultivo, representan aproximadamente el 99% de la producción total a nivel departamental. Sobresale considerablemente el municipio de Alto Beni como primer productor de banano.

## Ficha técnica

- **Capa original:** `geonode:banano_4ffce2c28a1a74362264ab7984f5dc7f`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f`).
[^metadata]: Metadatos de geonode:banano_4ffce2c28a1a74362264ab7984f5dc7f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banano_4ffce2c28a1a74362264ab7984f5dc7f/datapackage.json`).
