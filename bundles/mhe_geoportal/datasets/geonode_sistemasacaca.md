---
type: "Dataset"
title: "SistemaSacaca"
description: "Capa vectorial geonode:SistemaSacaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemasacaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemasacaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/metadata.json"
    title: "Metadatos de geonode:SistemaSacaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SistemaSacaca"
    alt_label:
      - "geonode:SistemaSacaca"
      - "geodatosbolivia_mhe_geoportal_geonode_sistemasacaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemasacaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 262371
      sha256: "9fd485fab19a883fd88399884b144997c4b995db396042a1699ffee60d4d162b"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemasacaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1540093
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemasacaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 253779
      sha256: "ba1d98aa638989e1a56a952060cfa1e8c2d25b6260c44a56c221a8b88d280824"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.748096, -18.469143, -65.71178, -17.848557]
---

# SistemaSacaca

Capa vectorial geonode:SistemaSacaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:SistemaSacaca`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sistemasacaca`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemasacaca)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5945
- **Extensión WGS84:** `[-66.748096, -18.469143, -65.71178, -17.848557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemasacaca) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemasacaca`).
[^metadata]: Metadatos de geonode:SistemaSacaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemasacaca/datapackage.json`).
