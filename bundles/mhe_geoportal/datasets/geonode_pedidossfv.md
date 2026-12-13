---
type: "Dataset"
title: "Pedidossfv"
description: "Capa vectorial geonode:Pedidossfv de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_pedidossfv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_pedidossfv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/metadata.json"
    title: "Metadatos de geonode:Pedidossfv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pedidossfv"
    alt_label:
      - "geonode:Pedidossfv"
      - "geodatosbolivia_mhe_geoportal_geonode_pedidossfv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_pedidossfv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 287076
      sha256: "6a9e22822a5d408302a32d59b223784570f3dcda9350b6c3e1741b5e3866ddaa"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_pedidossfv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2225150
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_pedidossfv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138542
      sha256: "e8e02c963b8bdd5e150e69262689e35bbd367cf12c66cf6e26065bb4a9f51e09"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.526204, -21.489352, -64.089582, -17.308252]
---

# Pedidossfv

Capa vectorial geonode:Pedidossfv de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Pedidossfv`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_pedidossfv`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_pedidossfv)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5683
- **Extensión WGS84:** `[-68.526204, -21.489352, -64.089582, -17.308252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_pedidossfv) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_pedidossfv`).
[^metadata]: Metadatos de geonode:Pedidossfv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidossfv/datapackage.json`).
