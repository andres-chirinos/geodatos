---
type: "Dataset"
title: "beni_lineaBT"
description: "Capa vectorial geonode:beni_lineaBT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_lineabt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_lineabt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/metadata.json"
    title: "Metadatos de geonode:beni_lineaBT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "beni_lineaBT"
    alt_label:
      - "geonode:beni_lineaBT"
      - "geodatosbolivia_mhe_geoportal_geonode_beni_lineabt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_lineabt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1689344
      sha256: "1a6072ec1088d54ab677c49e9ad72fd5a582f46d34184a827ad157ba5b069e73"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_lineabt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11811065
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_lineabt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 427090
      sha256: "5b72a940108d5e9b6bda6c6a29f018bcbc26f34f895677b2d7ebe10a5f9c01cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.533241, -15.735294, -61.871652, -12.289719]
---

# beni_lineaBT

Capa vectorial geonode:beni_lineaBT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:beni_lineaBT`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_beni_lineabt`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_lineabt)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33088
- **Extensión WGS84:** `[-67.533241, -15.735294, -61.871652, -12.289719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_lineabt) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_lineabt`).
[^metadata]: Metadatos de geonode:beni_lineaBT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineabt/datapackage.json`).
