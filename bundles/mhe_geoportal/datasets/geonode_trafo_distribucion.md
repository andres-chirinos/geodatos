---
type: "Dataset"
title: "trafo_distribucion"
description: "Capa vectorial geonode:trafo_distribucion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/metadata.json"
    title: "Metadatos de geonode:trafo_distribucion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "trafo_distribucion"
    alt_label:
      - "geonode:trafo_distribucion"
      - "geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89802
      sha256: "fc67acd7e2868ad9601460f90462c206a4503452fc8383cd789d1779f21e70be"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1013384
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42658
      sha256: "9f21d5c574865a4e1a4b6c4a44bd7ee0379b0617c0f82e90a064eb371cad0ee4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.262933, -18.793044, -66.826471, -17.847251]
---

# trafo_distribucion

Capa vectorial geonode:trafo_distribucion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:trafo_distribucion`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 977
- **Extensión WGS84:** `[-68.262933, -18.793044, -66.826471, -17.847251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafo_distribucion`).
[^metadata]: Metadatos de geonode:trafo_distribucion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafo_distribucion/datapackage.json`).
