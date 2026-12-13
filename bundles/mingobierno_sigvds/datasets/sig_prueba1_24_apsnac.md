---
type: "Dataset"
title: "24_APsNAC"
description: "areas protegidas"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mingobierno_sigvds"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:24_APsNAC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "24_APsNAC"
    alt_label:
      - "SIG_PRUEBA1:24_APsNAC"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1633861
      sha256: "723bc5fe8a12fc1d489fff3f3625cc1320e7f6047b28205b5094b7e8a025cec4"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4220119
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135120
      sha256: "d55e00cc8730049b6925aafaaecc9683e93ff61ade1e076b067f493796ba72ea"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mingobierno_sigvds.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.904341, -57.454202, -11.278329]
---

# 24_APsNAC

areas protegidas

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:24_APsNAC`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-69.361466, -22.904341, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_24_apsnac`).
[^metadata]: Metadatos de SIG_PRUEBA1:24_APsNAC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_24_apsnac/datapackage.json`).
