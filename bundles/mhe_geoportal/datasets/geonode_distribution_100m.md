---
type: "Dataset"
title: "DISTRIBUTION_100m"
description: "Capa vectorial geonode:DISTRIBUTION_100m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_distribution_100m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_distribution_100m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/metadata.json"
    title: "Metadatos de geonode:DISTRIBUTION_100m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DISTRIBUTION_100m"
    alt_label:
      - "geonode:DISTRIBUTION_100m"
      - "geodatosbolivia_mhe_geoportal_geonode_distribution_100m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_distribution_100m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20397729
      sha256: "23fa9833acdfe1d6902191ba42becad91a535c650b99d8b573ffe476855a172c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_distribution_100m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 598698663
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_distribution_100m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14568890
      sha256: "46311e3f3bf3b554906302d29ad60b51ed3d5c72fc37f79b351a480ffabd3ba3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.632, -22.895, -57.464, -12.923]
---

# DISTRIBUTION_100m

Capa vectorial geonode:DISTRIBUTION_100m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:DISTRIBUTION_100m`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_distribution_100m`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_distribution_100m)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-69.632, -22.895, -57.464, -12.923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_distribution_100m) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_distribution_100m`).
[^metadata]: Metadatos de geonode:DISTRIBUTION_100m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_100m/datapackage.json`).
