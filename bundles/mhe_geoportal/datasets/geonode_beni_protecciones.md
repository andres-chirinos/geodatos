---
type: "Dataset"
title: "beni_protecciones"
description: "Capa vectorial geonode:beni_protecciones de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_protecciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_protecciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/metadata.json"
    title: "Metadatos de geonode:beni_protecciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "beni_protecciones"
    alt_label:
      - "geonode:beni_protecciones"
      - "geodatosbolivia_mhe_geoportal_geonode_beni_protecciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_protecciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42592
      sha256: "e4d50693e0103881fc4e13f1f7d6ed163caad4df35786c8d83711a4f1d2c94a9"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_protecciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 234390
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_protecciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31289
      sha256: "407c25a4d3159a4a76b96341be351bf2271a98b41855e6d92300d4c535c3d568"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.533057, -15.687169, -61.885955, -12.413718]
---

# beni_protecciones

Capa vectorial geonode:beni_protecciones de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:beni_protecciones`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_beni_protecciones`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_protecciones)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 638
- **Extensión WGS84:** `[-67.533057, -15.687169, -61.885955, -12.413718]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_protecciones) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_protecciones`).
[^metadata]: Metadatos de geonode:beni_protecciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_protecciones/datapackage.json`).
