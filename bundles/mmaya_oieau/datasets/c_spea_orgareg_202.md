---
type: "Dataset"
title: "orgareg_202"
description: "Capa vectorial c_spea:orgareg_202 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_202"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_202)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/metadata.json"
    title: "Metadatos de c_spea:orgareg_202 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "orgareg_202"
    alt_label:
      - "c_spea:orgareg_202"
      - "geodatosbolivia_mmaya_oieau_c_spea_orgareg_202"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_202/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4317067
      sha256: "94afad09cb1873469170e6c725fcb9ce8d06ab1834b4bd7f17a70bd4f91f5d36"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_202/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10406366
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_202/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 553704
      sha256: "5fac406adbdebfbc64d68e23b610c1fdd187786a2ba5dfb66f0d83a3affd16b2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [0.825995, 42.571474, 7.448039, 50.169299]
---

# orgareg_202

Capa vectorial c_spea:orgareg_202 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:orgareg_202`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_orgareg_202`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_202)[^archive]
- **Fecha de archivado:** `2026-05-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 82
- **Extensión WGS84:** `[0.825995, 42.571474, 7.448039, 50.169299]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_202) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_202`).
[^metadata]: Metadatos de c_spea:orgareg_202 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_202/datapackage.json`).
