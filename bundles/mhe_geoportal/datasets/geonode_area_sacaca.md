---
type: "Dataset"
title: "Area_Sacaca"
description: "Capa vectorial geonode:Area_Sacaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_sacaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_area_sacaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/metadata.json"
    title: "Metadatos de geonode:Area_Sacaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area_Sacaca"
    alt_label:
      - "geonode:Area_Sacaca"
      - "geodatosbolivia_mhe_geoportal_geonode_area_sacaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_sacaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 370679
      sha256: "dc3814933aa6e8487f18d0d7c892f482a2c324f9fabae691e5b8a50a3784ceae"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_sacaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2280739
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_sacaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280778
      sha256: "6c048ca105499ebf37c54c9e4e5926bef554b62000e558cfa9cefbe7f70053e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.748096, -18.54578, -65.5253, -17.848557]
---

# Area_Sacaca

Capa vectorial geonode:Area_Sacaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Area_Sacaca`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_area_sacaca`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_sacaca)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9282
- **Extensión WGS84:** `[-66.748096, -18.54578, -65.5253, -17.848557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_area_sacaca) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_sacaca`).
[^metadata]: Metadatos de geonode:Area_Sacaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_sacaca/datapackage.json`).
