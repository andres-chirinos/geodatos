---
type: "Dataset"
title: "product"
description: "Capa vectorial bo_satd_katari:product de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_product"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_product)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/metadata.json"
    title: "Metadatos de bo_satd_katari:product en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "product"
    alt_label:
      - "bo_satd_katari:product"
      - "geodatosbolivia_mmaya_oieau_bo_satd_katari_product"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_product/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10580
      sha256: "6deb36b3ed496960a28deae4951ec0629555ecf0c08a499c4c7a9f405e70f797"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_product/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37314
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_product/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30835
      sha256: "979fbb929068414ac7f8652170f7d0a17da7f9aaafa53ae767c021bdc02ae90f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.38979, -26.195208, -52.014736, -8.330318]
---

# product

Capa vectorial bo_satd_katari:product de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bo_satd_katari:product`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_bo_satd_katari_product`](https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_product)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-76.38979, -26.195208, -52.014736, -8.330318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_product) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_product`).
[^metadata]: Metadatos de bo_satd_katari:product en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_product/datapackage.json`).
