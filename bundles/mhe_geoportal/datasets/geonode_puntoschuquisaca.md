---
type: "Dataset"
title: "PuntosChuquisaca"
description: "Capa vectorial geonode:PuntosChuquisaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/metadata.json"
    title: "Metadatos de geonode:PuntosChuquisaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PuntosChuquisaca"
    alt_label:
      - "geonode:PuntosChuquisaca"
      - "geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 222262
      sha256: "922e81deeb3f40178b1730e012e906ea8839963902b794047797d56f7688d3b7"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2588904
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114051
      sha256: "9f49776672c596f932620639f482a35d716327cdb74adae58bc5acc0a754103c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.068146, -20.440906, -64.082506, -18.694378]
---

# PuntosChuquisaca

Capa vectorial geonode:PuntosChuquisaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:PuntosChuquisaca`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5890
- **Extensión WGS84:** `[-65.068146, -20.440906, -64.082506, -18.694378]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntoschuquisaca`).
[^metadata]: Metadatos de geonode:PuntosChuquisaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntoschuquisaca/datapackage.json`).
