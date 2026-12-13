---
type: "Dataset"
title: "LineaDonDiego"
description: "Capa vectorial geonode:LineaDonDiego de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineadondiego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineadondiego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/metadata.json"
    title: "Metadatos de geonode:LineaDonDiego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LineaDonDiego"
    alt_label:
      - "geonode:LineaDonDiego"
      - "geodatosbolivia_mhe_geoportal_geonode_lineadondiego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineadondiego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 531071
      sha256: "12d3acdcb3bebb0f4927805e6de0a233107ba792245f62da615e004a6e50187f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineadondiego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3129745
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineadondiego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 390171
      sha256: "591ea05b0d77b8462ee8ff575af1da9bbaf270a06d49e33cf50cd90a78b55de5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.834547, -20.596401, -64.790367, -19.088001]
---

# LineaDonDiego

Capa vectorial geonode:LineaDonDiego de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LineaDonDiego`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lineadondiego`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineadondiego)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11612
- **Extensión WGS84:** `[-65.834547, -20.596401, -64.790367, -19.088001]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineadondiego) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineadondiego`).
[^metadata]: Metadatos de geonode:LineaDonDiego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineadondiego/datapackage.json`).
