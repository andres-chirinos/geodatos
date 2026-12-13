---
type: "Dataset"
title: "Trafos_DOn_Diego"
description: "Capa vectorial geonode:Trafos_DOn_Diego de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/metadata.json"
    title: "Metadatos de geonode:Trafos_DOn_Diego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trafos_DOn_Diego"
    alt_label:
      - "geonode:Trafos_DOn_Diego"
      - "geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18429
      sha256: "e55abdf0c093b3763764a65ac8590b8aa5a5a32bbad16642635c4ed26eaa72d8"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78216
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27895
      sha256: "25c723ff2d1b730d0406b4e301b1bcdcb88257f176883be3e878307255986f6a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.83427, -20.59629, -64.83278, -19.09728]
---

# Trafos_DOn_Diego

Capa vectorial geonode:Trafos_DOn_Diego de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Trafos_DOn_Diego`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 420
- **Extensión WGS84:** `[-65.83427, -20.59629, -64.83278, -19.09728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafos_don_diego`).
[^metadata]: Metadatos de geonode:Trafos_DOn_Diego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos_don_diego/datapackage.json`).
