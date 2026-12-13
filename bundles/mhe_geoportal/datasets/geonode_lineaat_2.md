---
type: "Dataset"
title: "LineaAT_2"
description: "Capa vectorial geonode:LineaAT_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaat_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineaat_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/metadata.json"
    title: "Metadatos de geonode:LineaAT_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LineaAT_2"
    alt_label:
      - "geonode:LineaAT_2"
      - "geodatosbolivia_mhe_geoportal_geonode_lineaat_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaat_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19576
      sha256: "47bd704b6db0eb0ad0e30fcfd5c2963dedc3b620aca3cc719dc9a5487fef9d6a"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaat_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167711
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaat_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32852
      sha256: "f5ce61c4b15fccd43e5323ceace116bf41120cd2d5403d2fc68e96c8e3a1997f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.27764, -17.651266, -67.12677, -17.382176]
---

# LineaAT_2

Capa vectorial geonode:LineaAT_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LineaAT_2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lineaat_2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaat_2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-67.27764, -17.651266, -67.12677, -17.382176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineaat_2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaat_2`).
[^metadata]: Metadatos de geonode:LineaAT_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaat_2/datapackage.json`).
