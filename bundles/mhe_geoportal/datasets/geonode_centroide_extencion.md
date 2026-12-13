---
type: "Dataset"
title: "Centroide_Extencion"
description: "Capa vectorial geonode:Centroide_Extencion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_centroide_extencion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_centroide_extencion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/metadata.json"
    title: "Metadatos de geonode:Centroide_Extencion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centroide_Extencion"
    alt_label:
      - "geonode:Centroide_Extencion"
      - "geodatosbolivia_mhe_geoportal_geonode_centroide_extencion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_centroide_extencion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 715777
      sha256: "20919edd8a08cead211327af96b22baa9263bd723320d52e3841429431951c4e"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_centroide_extencion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8015312
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_centroide_extencion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 337865
      sha256: "d06b585b7e65020421fbf1a12200bdb41bf9f4a6b3cab8bf26e73a832523d75d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5981, -22.8504, -57.7282, -10.4269]
---

# Centroide_Extencion

Capa vectorial geonode:Centroide_Extencion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Centroide_Extencion`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_centroide_extencion`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_centroide_extencion)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7189
- **Extensión WGS84:** `[-69.5981, -22.8504, -57.7282, -10.4269]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_centroide_extencion) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_centroide_extencion`).
[^metadata]: Metadatos de geonode:Centroide_Extencion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroide_extencion/datapackage.json`).
