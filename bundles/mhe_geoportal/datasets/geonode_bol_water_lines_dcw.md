---
type: "Dataset"
title: "BOL_water_lines_dcw"
description: "Capa vectorial geonode:BOL_water_lines_dcw de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/metadata.json"
    title: "Metadatos de geonode:BOL_water_lines_dcw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BOL_water_lines_dcw"
    alt_label:
      - "geonode:BOL_water_lines_dcw"
      - "geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 835870
      sha256: "b863da3e83c3d6d3d116156a8fdf576439204412991e1e9325bb9e31761c62c1"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2776805
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 330619
      sha256: "c7d4da07bd7f50f05c8d86959ff0cc8dfe8542c6e86377fda0f05492bd5893c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.60833, -22.891672, -57.466659, -9.801257]
---

# BOL_water_lines_dcw

Capa vectorial geonode:BOL_water_lines_dcw de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BOL_water_lines_dcw`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3427
- **Extensión WGS84:** `[-69.60833, -22.891672, -57.466659, -9.801257]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_water_lines_dcw`).
[^metadata]: Metadatos de geonode:BOL_water_lines_dcw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_lines_dcw/datapackage.json`).
